package com.gpl.rpg.AndorsTrail.controller;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

public final class ItemControllerTest {

	@Test
	public void applyMarketCostMarkupAppliesPercentAndRoundsDown() {
		assertEquals(16, ItemController.applyMarketCostMarkup(15, 10));
	}

	@Test
	public void applyMarketCostMarkupLeavesPriceUnchangedWhenMarkupIsAbsentOrZero() {
		assertEquals(15, ItemController.applyMarketCostMarkup(15, null));
		assertEquals(15, ItemController.applyMarketCostMarkup(15, 0));
	}

	@Test
	public void applyMarketCostMarkupCapsResultAtIntegerMaximum() {
		assertEquals(Integer.MAX_VALUE, ItemController.applyMarketCostMarkup(Integer.MAX_VALUE, 100));
	}
}
